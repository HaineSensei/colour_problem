use std::{array::from_fn, collections::HashMap, fmt::Display};
use Colour::*;

#[derive(Clone, Copy, PartialEq, Eq, Hash)]
enum Colour {
    Blue,
    Red,
    Yellow
}

impl Colour {
    fn other(c1: Self,c2: Self) -> Result<Self,&'static str> {
        Ok(match (c1, c2) {
            (Blue, Blue) | (Red, Red) | (Yellow, Yellow) => return Err("no other of one colour"),
            (Blue, Red) | (Red, Blue) => Yellow,
            (Blue, Yellow) | (Yellow, Blue) => Red,
            (Red, Yellow) | (Yellow, Red) => Blue,
        })
    }
}

impl Display for Colour {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        let colour_code = match self {
            Blue => "34",
            Red => "31",
            Yellow => "33",
        };
        write!(f,"\x1b[{colour_code}m\u{2588}\u{2588}\u{2588}")
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Hash)]
struct Arrangement<const N: usize> {
    contents: [Colour;N]
}

#[derive(Clone, Copy)]
struct PairIndex<const N: usize>(usize);

impl<const N: usize> PairIndex<N> {
    fn all() -> impl Iterator<Item = Self> {
        (0..(N-1)).map(|x| Self(x))
    }
}

impl<const N: usize> Arrangement<N> {
    fn changeable(self) -> impl Iterator<Item = PairIndex<N>> {
        PairIndex::all().filter(
            move |x| {
                let idx = x.0; 
                let Self { contents} = self; 
                contents[idx] != contents[idx+1]
            }
        )
    }

    fn changed(self, idx: PairIndex<N>) -> Result<Self,&'static str> {
        let Self { mut contents } = self;
        let PairIndex(idx) = idx;
        let [c1, c2] = from_fn(|i|contents[idx+i]);
        let c3 = Colour::other(c1,c2)?;
        contents[idx] = c3;
        contents[idx+1] = c3;
        Ok(Self{contents})
    }

    fn changes(self) -> impl Iterator<Item = Self> {
        self.changeable().map(move |idx| self.changed(idx).unwrap())
    }

    fn equal(self) -> bool {
        let Self { contents } = self;
        if N > 0 {
            let c = contents[0];
            contents[1..].iter().all(|&x|x==c)
        } else {
            true
        }
    }
}

impl<const N: usize> Display for Arrangement<N> {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        let out: String = self.contents.iter().map(|x|format!("{x}")).collect();
        write!(f,"{out}\x1b[0m")
    }
}

fn recover_chain<const N: usize>(last:Arrangement<N>,history:&HashMap<Arrangement<N>,Option<Arrangement<N>>>) -> Vec<Arrangement<N>> {
    let mut current = vec![last];
    while let Some(prev) = history[&current.last().unwrap()] {
        current.push(prev);
    }
    current.reverse();
    current
}

fn main() {
    let initial = Arrangement{contents: [Blue, Blue, Red, Yellow, Red]};
    let mut history: HashMap<Arrangement<5>, Option<Arrangement<5>>> = HashMap::new();
    history.insert(initial,None);
    let mut currents = vec![initial];
    let out;
    'full: loop {
        let mut nexts = Vec::new();
        for &current in &currents {
            for next in current.changes() {
                if !history.contains_key(&next) {
                    history.insert(next,Some(current));
                    if next.equal() {
                        out = next;
                        break 'full;
                    }
                    nexts.push(next);
                }
            }
        }
        currents = nexts;
    }
    let chain = recover_chain(out,&history);
    for arrangement in chain {
        println!("{arrangement}");
    }
}
